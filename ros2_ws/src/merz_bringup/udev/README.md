# udev rules

One file per device, so a stable name does not depend on the order the USB devices were found.
```bash
sudo cp 99-merz-*.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules && sudo udevadm trigger
ls -l /dev/rplidar /dev/c920
```
The vendor and product IDs are the expected values for these models. Checked so far: the RPLIDAR S2 adapter is a CP210x,
`10c4:ea60` (logbook 2026-11-30). The C1 adapter probably has the same ID, so while both LIDARs are around, match on the
adapter's serial number (`udevadm info -a -n /dev/ttyUSB0 | grep serial`) or the physical port instead (OPEN_ISSUES #31).
C920 and D455/D435i IDs: check with `lsusb` and log them.
