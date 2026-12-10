# Wlp 

**Wlp is a small and lightweight powermenu for Wayland**



![0e6f577f6dddbe49437fad03a9104ac5.png](./_resources/0e6f577f6dddbe49437fad03a9104ac5.png)



- built with LayerShell -> anchored to the top of the screen
- 5 functions
	- shutdown
	- reboot
	- lock-session
	- logout
	- hibernate
 - Can be customized with CSS
 - simple install

Tested on Arch Linux with [MangoWM](https://mangowm.github.io/)

### How to install
- [clone the repo](https://github.com/hex0x93/wlp.git)
- `cd wlp`
- `sudo python install.py`
- `type wlp`
- done.

### Requirements
- Wayland and a compositor that supports the LayerShell Protocol
- Python
- GTK4
- Gtk4LayerShell
- SystemD -> needs loginctl


**Gtk4 as well as Gtk4LayerShell are available in most distros**

This is my first real project, did it because I wanted a powermenu for MangoWM and also to improve my Python knowledge.
