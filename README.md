Ghost Scanner - Herramienta de Pentesting con Nmap
Una herramienta en Python que automatiza 5 combinaciones avanzadas de Nmap para pentesting profesional en entornos autorizados, creada por [TuNombre] para la comunidad SyntaxLab.
Características

Ghost Scanner: Escaneo sigiloso con máxima evasión.
Lightning Recon: Reconocimiento rápido y completo de redes.
Deep Diver: Análisis exhaustivo de un host individual.
Firewall Mapper: Mapeo de firewalls y técnicas de bypass.
Service Hunter: Enumeración intensiva de servicios.
Modo interactivo y no interactivo con soporte para argumentos.
Indicador de progreso y manejo de resultados en un directorio dedicado.

Requisitos

Python 3.6+
Nmap instalado:
Linux: sudo apt-get install nmap
Windows: Descargar e instalar desde https://nmap.org/download.html


Permisos de root/administrador para algunos escaneos (e.g., Ghost Scanner, Firewall Mapper)

Instalación
git clone https://github.com/qius-alx/ghost-scanner.git
cd ghost-scanner
pip install -r requirements.txt

Uso
Modo Interactivo
python ghost_scanner.py --interactive


Selecciona una opción (1-5) y sigue las instrucciones.

Modo No Interactivo
python ghost_scanner.py -t 192.168.1.0/24 -s 1


-t: Objetivo (red o host).

-s: Tipo de escaneo (1-5).

--info: Muestra información detallada de los escaneos.

--version: Muestra la versión.

Linux: Usa sudo python ghost_scanner.py si es necesario.

Windows: Ejecuta como administrador si es necesario.


Ejemplo
sudo python ghost_scanner.py -t 192.168.1.0/24 -s 1


Revisa los resultados en el directorio ghost_scanner_results.

Aviso Legal
Esta herramienta es para fines educativos y auditorías autorizadas. El uso indebido es responsabilidad del usuario. Asegúrate de tener permiso explícito por escrito antes de realizar cualquier escaneo.
Autor
qius-alx - Creador de Ghost Scanner para la comunidad SyntaxLab.
Licencia
MIT License