// Verifica certificados GP6 por aritmética entera.
// Autor: Codex (OpenAI). Ningún humano revisó este código.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <utility>
#include <vector>

#include <unistd.h>

namespace {

constexpr int point_count = 6;
constexpr int edge_count = 15;
constexpr int difference_count = point_count - 1;
constexpr int absent = -1;
constexpr int variable_count = point_count;
using PointArray = std::array<int, point_count>;
using Row = std::array<unsigned, edge_count>;
using Edge = std::pair<int, int>;
using Edges = std::array<Edge, edge_count>;
using Polynomial = std::array<int, variable_count>;
enum class Scope { general, collinear, all };

const Edges edges = [] {
    Edges result{};
    int index = 0;
    for (int p = 0; p < point_count; ++p) {
        for (int q = p + 1; q < point_count; ++q) {
            result[index++] = {p, q};
        }
    }
    return result;
}();

const auto subset_mass = [] {
    std::array<Polynomial, 1 << point_count> table{};
    for (unsigned mask = 0; mask < table.size(); ++mask) {
        auto& coefficients = table[mask];
        for (int p = 0; p < point_count; ++p) {
            if (mask & (1u << p)) {
                ++coefficients[0];
                for (int i = p; i < difference_count; ++i) {
                    ++coefficients[i + 1];
                }
            }
        }
    }
    return table;
}();

unsigned mark(int point) {
    return point == absent ? 0u : (1u << point);
}

struct Pattern {
    std::array<PointArray, point_count> host{};
    int count = 0;
    bool has_long_line = false;

    explicit Pattern(const std::string& word) {
        if (word.size() != edge_count) {
            throw std::runtime_error("el patrón debe tener quince letras");
        }
        std::array<std::array<unsigned, point_count>, edge_count> neighbors{};
        for (int i = 0; i < edge_count; ++i) {
            int place = word[i] - 'a';
            if (place < 0 || place > count || place >= edge_count) {
                throw std::runtime_error("primera aparición de letra no canónica");
            }
            if (place == count) {
                ++count;
            }
            const auto [p, q] = edges[i];
            host[p][q] = host[q][p] = place;
            neighbors[place][p] |= mark(q);
            neighbors[place][q] |= mark(p);
        }
        // Los componentes conexos de cada color deben ser cliques.
        for (const auto& graph : neighbors) {
            for (int p = 0; p < point_count; ++p) {
                if (graph[p] == 0) {
                    continue;
                }
                const unsigned component = graph[p] | mark(p);
                has_long_line |= subset_mass[component][0] > 2;
                for (int q = 0; q < point_count; ++q) {
                    if ((component & mark(q)) && (graph[q] | mark(q)) != component) {
                        throw std::runtime_error("una letra no induce cliques disjuntas");
                    }
                }
            }
        }
    }

    std::array<Row, point_count> rows(const PointArray& pivots) const {
        std::array<Row, point_count> result{};
        for (int s = 0; s < point_count; ++s) {
            auto& row = result[s];
            for (int t = s + 1; t < point_count; ++t) {
                const int pivot = pivots[s];
                const int point = pivots[t];
                // La recta pivot-point determina la clase. Si tiene un
                // punto de R vivo, adjuntarlo a su anfitrión en esta fila.
                row[host[pivot][point]] |= mark(point);
            }
        }
        return result;
    }
};

template <std::size_t length>
std::array<int, length> decode_permutation(const std::string& word, int size, char first) {
    if (static_cast<int>(word.size()) != size) {
        throw std::runtime_error("longitud incorrecta de una permutación");
    }
    std::array<int, length> result{};
    unsigned seen = 0;
    for (int index = 0; index < size; ++index) {
        const int value = word[index] - first;
        if (value < 0 || value >= size || (seen & mark(value))) {
            throw std::runtime_error("la permutación contiene símbolos inválidos o repetidos");
        }
        result[index] = value;
        seen |= mark(value);
    }
    return result;
}

// Comprueba F >= 0 en q >= 0 y δ−t < 1, incluyendo la frontera por
// continuidad. Los vértices son el origen y los interceptos positivos.
// Los rayos son los ejes admisibles y los pares que se compensan.
std::string counterexample(const Polynomial& form, const Polynomial& trigger) {
    const int origin = form.front();
    const int allowance = 1 - trigger.front();
    if (origin < 0) {
        return "todos los pesos de R iguales a 1";
    }
    for (int i = 0; i < difference_count; ++i) {
        const int slope = form[i + 1];
        const int cut_slope = trigger[i + 1];
        if (cut_slope > 0) {
            if (origin * cut_slope + slope * allowance < 0) {
                const int step = -2 * slope;
                return "q_" + std::to_string(i) + "=" +
                       std::to_string(allowance * step - 1) + "/" + std::to_string(cut_slope * step);
            }
            for (int j = 0; j < difference_count; ++j) {
                if (trigger[j + 1] < 0 &&
                    -trigger[j + 1] * slope + cut_slope * form[j + 1] < 0) {
                    return "q_" + std::to_string(i) + "=" + std::to_string(-trigger[j + 1] * (origin + 1)) +
                           " y q_" + std::to_string(j) + "=" + std::to_string(cut_slope * (origin + 1));
                }
            }
        } else if (slope < 0) {
            return "q_" + std::to_string(i) + "=" + std::to_string(origin + 1);
        }
    }
    return "";
}

std::string placement_error(unsigned before_old, unsigned before_new, unsigned old, unsigned next,
                            int delta, int distance) {
    Polynomial lower{};
    Polynomial upper{};
    const auto& left_mass = subset_mass[before_old];
    const auto& right_mass = subset_mass[before_new];
    const auto& removed = subset_mass[mark(delta)];
    const auto& old_ticket = subset_mass[old];
    const auto& new_ticket = subset_mass[next];
    Polynomial trigger{};
    for (int c = 0; c < variable_count; ++c) {
        const int difference = left_mass[c] - right_mass[c];
        lower[c] = difference;
        upper[c] = removed[c] - old_ticket[c] + new_ticket[c] - difference;
        trigger[c] = removed[c] - old_ticket[c];
    }
    lower[0] -= std::max(0, distance);
    upper[0] -= std::max(0, -distance);
    for (const auto& constraint : {std::pair{"borde izquierdo", lower}, std::pair{"borde derecho", upper}}) {
        const std::string witness = counterexample(constraint.second, trigger);
        if (!witness.empty()) {
            return std::string(constraint.first) + " falla con " + witness + " (demás q = 0)";
        }
    }
    return "";
}

void verify(const std::string& word, const std::string& sigma, const std::string& omega,
            bool adjacent, Scope scope) {
    const Pattern pattern(word);
    if ((scope == Scope::general && pattern.has_long_line) ||
        (scope == Scope::collinear && !pattern.has_long_line)) {
        throw std::runtime_error("patrón fuera de la familia elegida");
    }
    const auto pivots = decode_permutation<point_count>(sigma, point_count, '0');
    const auto hosts = decode_permutation<edge_count>(omega, pattern.count, 'a');
    const auto rows = pattern.rows(pivots);

    for (int s = 0; s < point_count - 1; ++s) {
        const auto& earlier = rows[s];
        const auto& later = rows[s + 1];
        const int delta = pivots[s + 1];
        std::array<unsigned, edge_count + 1> prefix_earlier{};
        std::array<unsigned, edge_count + 1> prefix_later{};
        for (int i = 0; i < pattern.count; ++i) {
            const int place = hosts[i];
            prefix_earlier[i + 1] = prefix_earlier[i] | earlier[place];
            prefix_later[i + 1] = prefix_later[i] | later[place];
        }
        for (int i = 0; i < pattern.count; ++i) {
            const int place = hosts[i];
            const unsigned old = earlier[place];
            if (old != 0) {
                const int radius = adjacent ? 1 : 0;
                std::string failures;
                bool found = false;
                for (int v = std::max(0, i - radius); v <= std::min(pattern.count - 1, i + radius); ++v) {
                    const int candidate = hosts[v];
                    const std::string fails = placement_error(
                        prefix_earlier[i], prefix_later[v], old, later[candidate], delta, v - i
                    );
                    if (fails.empty()) {
                        found = true;
                        break;
                    }
                    failures += ", " + std::string(1, static_cast<char>('a' + candidate)) + ": " + fails;
                }
                if (!found) {
                    throw std::runtime_error(
                        "sin testigo fijo en transición " + std::to_string(s + 1) +
                        ", lugar " + std::string(1, static_cast<char>('a' + place)) + failures
                    );
                }
            }
        }
    }
}

template <typename Visitor>
void partitions(int index, int colors, std::array<unsigned, edge_count>& masks,
                std::string& word, const Visitor& visit) {
    if (index == edge_count) {
        visit(word);
        return;
    }
    const auto [p, q] = edges[index];
    const unsigned endpoints = mark(p) | mark(q);
    for (int color = 0; color <= colors; ++color) {
        if ((masks[color] & endpoints) == 0) {
            masks[color] |= endpoints;
            word[index] = static_cast<char>('a' + color);
            partitions(index + 1, colors + (color == colors), masks, word, visit);
            masks[color] ^= endpoints;
        }
    }
}

struct Clique {
    unsigned vertices;
    unsigned edges;
};

const auto cliques_by_edge = [] {
    std::array<std::vector<Clique>, edge_count> lookup;
    for (unsigned vertices = 0; vertices < 1u << point_count; ++vertices) {
        if (subset_mass[vertices][0] < 2) {
            continue;
        }
        unsigned line_edges = 0;
        for (int index = 0; index < edge_count; ++index) {
            const auto [p, q] = edges[index];
            const unsigned ends = mark(p) | mark(q);
            if ((vertices & ends) == ends) {
                line_edges |= mark(index);
            }
        }
        for (int index = 0; index < edge_count; ++index) {
            if (line_edges & mark(index)) {
                lookup[index].push_back({vertices, line_edges});
            }
        }
    }
    return lookup;
}();

template <typename Visitor>
void group_cliques(const std::vector<Clique>& lines, std::size_t index, int colors,
                   std::array<unsigned, edge_count>& masks, std::string& word,
                   const Visitor& visit) {
    if (index == lines.size()) {
        visit(word);
        return;
    }
    const auto [vertices, line_edges] = lines[index];
    for (int color = 0; color <= colors; ++color) {
        if ((masks[color] & vertices) == 0) {
            masks[color] |= vertices;
            for (int i = 0; i < edge_count; ++i) {
                if (line_edges & mark(i)) {
                    word[i] = static_cast<char>('a' + color);
                }
            }
            group_cliques(lines, index + 1, colors + (color == colors), masks, word, visit);
            masks[color] ^= vertices;
        }
    }
}

template <typename Visitor>
void clique_partitions(unsigned remaining, std::vector<Clique>& lines, bool has_long,
                       const Visitor& visit) {
    if (remaining == 0) {
        if (has_long) {
            std::array<unsigned, edge_count> masks{};
            std::string word(edge_count, 'a');
            group_cliques(lines, 0, 0, masks, word, visit);
        }
        return;
    }
    int first_edge = 0;
    while ((remaining & mark(first_edge)) == 0) {
        ++first_edge;
    }
    for (const auto& line : cliques_by_edge[first_edge]) {
        if ((remaining & line.edges) == line.edges) {
            lines.push_back(line);
            clique_partitions(remaining ^ line.edges, lines,
                              has_long || subset_mass[line.vertices][0] > 2, visit);
            lines.pop_back();
        }
    }
}

struct Options {
    std::string input;
    std::string missing;
    bool partial = false;
    bool adjacent = false;
    bool enumerate_only = false;
    unsigned time_limit = 180;
    Scope scope = Scope::general;
};

Options get_options(int argc, char** argv) {
    Options options;
    for (int i = 1; i < argc; ++i) {
        std::string token = argv[i];
        if (token == "--parcial") {
            options.partial = true;
        } else if (token == "--adyacentes") {
            options.adjacent = true;
        } else if (token == "--enumerar") {
            options.enumerate_only = true;
        } else if (token == "--ternas") {
            options.scope = Scope::collinear;
        } else if (token == "--todos") {
            options.scope = Scope::all;
        } else if (token == "--faltantes" && i + 1 < argc) {
            options.missing = argv[++i];
        } else if (token == "--tope" && i + 1 < argc) {
            const std::string seconds = argv[++i];
            std::size_t used = 0;
            unsigned long amount = std::stoul(seconds, &used);
            if (amount == 0 || amount > 86'400 || used != seconds.size()) {
                throw std::runtime_error("tope de tiempo inválido");
            }
            options.time_limit = static_cast<unsigned>(amount);
        } else if (!token.empty() && token.front() != '-' && options.input.empty()) {
            options.input = token;
        } else {
            throw std::runtime_error("opción o argumento inválido: " + token);
        }
    }
    if (options.input.empty() == !options.enumerate_only) {
        throw std::runtime_error("uso: verificar ARCHIVO [--adyacentes] [--parcial] [--faltantes ARCHIVO] [--ternas|--todos] [--tope SEGUNDOS], o verificar --enumerar");
    }
    return options;
}

} // namespace

int main(int argc, char** argv) {
    try {
        const Options options = get_options(argc, argv);
        alarm(options.time_limit);
        std::unordered_set<std::string> seen;
        if (!options.enumerate_only) {
            std::ifstream input(options.input);
            if (!input) {
                throw std::runtime_error("no se puede abrir el archivo de certificados");
            }
            std::string line;
            for (std::size_t number = 1; std::getline(input, line); ++number) {
                std::istringstream parser(line);
                std::string word, sigma, omega, trailing;
                if (!(parser >> word >> sigma >> omega) || (parser >> trailing)) {
                    throw std::runtime_error("línea " + std::to_string(number) + ": se esperaban tres campos");
                }
                if (!seen.insert(word).second) {
                    throw std::runtime_error("patrón repetido: " + word);
                }
                try {
                    verify(word, sigma, omega, options.adjacent, options.scope);
                } catch (const std::exception& error) {
                    throw std::runtime_error("línea " + std::to_string(number) + ", patrón " +
                                             word + ": " + error.what());
                }
            }
            if (!input.eof()) {
                throw std::runtime_error("error al leer los certificados");
            }
        }

        std::ofstream missing_file;
        if (!options.missing.empty()) {
            missing_file.open(options.missing);
            if (!missing_file) {
                throw std::runtime_error("no se puede abrir la salida de faltantes");
            }
        }
        std::array<unsigned, edge_count> masks{};
        std::string candidate(edge_count, 'a');
        std::size_t total = 0;
        std::size_t missing_count = 0;
        const auto record = [&](const std::string& word) {
            ++total;
            if (!options.enumerate_only && seen.find(word) == seen.end()) {
                ++missing_count;
                if (missing_file.is_open()) {
                    missing_file << word << '\n';
                }
            }
        };
        if (options.scope != Scope::collinear) {
            partitions(0, 0, masks, candidate, record);
        }
        if (options.scope != Scope::general) {
            std::vector<Clique> lines;
            clique_partitions((1u << edge_count) - 1, lines, false, record);
        }
        if (missing_file.is_open() && !missing_file) {
            throw std::runtime_error("error al escribir los faltantes");
        }
        std::cout << "Patrones enumerados " << total << '\n';
        if (!options.enumerate_only) {
            std::cout << "Certificados verificados " << seen.size() << '\n'
                      << "Patrones faltantes " << missing_count << '\n';
        }
        return (options.partial || missing_count == 0) ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
