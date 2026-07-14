# SE01 - Ender 3 V3 SE 01

**Máquina:** Ender 3 V3 SE (Unidad 01)  
**IP Tailscale:** 100.100.53.1  
**Usuario SSH:** pi  
**Repositorio:** https://github.com/ANGELESCALONABUENO/ender3-v3se-klipper-se01

## Configuración específica de SE01

- Puerto serie: /dev/ttyAMA0
- Sensor: BLTouch/CRTouch
- Motherboard: Creality 4.2.2 (STM32F103)
- Pantalla: Display integrado (si aplica)

## Actualizar configuración

```bash
# En SE01:
cd /home/pi/printer_data/config
git pull origin master
```

O vía webhook en Moonraker para actualizaciones automáticas.
