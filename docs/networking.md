# Práctica de redes y observabilidad

- Diseña una VNet ficticia 10.20.0.0/16 y dos subredes /24. Explica CIDR, rutas, DNS, ICMP, SNMP y Syslog.
- Ejecuta python -m labs.monitoring y analiza latencia (ms), pérdida (%), jitter (ms) y ancho de banda (Mbps).
- Compara una alerta fija de latencia > 100 ms con una de pérdida > 2%.
- Opcional: crea una VNet y VM de laboratorio en Azure, restringe SSH a tu IP autorizada y usa autenticación por clave. Instala el agente Datadog siguiendo documentación oficial; guarda claves fuera de Git. Configura presupuesto y elimina recursos al terminar.
- Entregable: diagrama, tabla de métricas y explicación de falsos positivos. No uses redes ni credenciales de terceros.

La simulación genera una medición cada 15 minutos durante siete días.

El jitter mide la variación del retardo entre paquetes.
