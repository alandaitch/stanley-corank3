#!/bin/sh
# Validacion propia por muestreo de certificados. Uso: sh correr_validacion.sh > validacion_propia.log
cd "$(dirname "$0")"
python3 validar_rl.py gp5 certs_completos 0.12 12 1500
python3 validar_rl.py gp5 certs_incompletos 0.01 12 1500
python3 validar_rl.py c3b certs_c3b 0.06 12 1500
for t in gp4 k1 c4 c3 gp3 gp2 c4r4 c5 r1; do mkdir -p tmp_val_$t; cp certs_otros/cert_${t}_*.json.gz tmp_val_$t/ 2>/dev/null; python3 validar_rl.py $t tmp_val_$t 0.25 12 1500; rm -rf tmp_val_$t; done
echo FIN validacion
