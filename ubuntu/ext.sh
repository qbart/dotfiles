#!/bin/bash

sudo apt install python3-nautilus libnotify-bin
mkdir -p ~/.local/share/nautilus-python/extensions

ln -s "$PWD/exts/image.py" ~/.local/share/nautilus-python/extensions/kiwi_image.py
