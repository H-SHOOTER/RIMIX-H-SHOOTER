#!/bin/bash

echo "Installing RIMIX-H-SHOOTER by MARUF HASAN..."

# র‍্যাপার স্ক্রিপ্ট তৈরি করা যাতে শুধু 'rimix' লিখলেই টুল রান হয়
echo "python \$HOME/RIMIX-H-SHOOTER/rimix.hshooter.py" > rimix
chmod +x rimix
chmod +x rimix.hshooter.py

# Termux এর বিন ফোল্ডারে কপি করা
cp rimix /data/data/com.termux/files/usr/bin/rimix
chmod +x /data/data/com.termux/files/usr/bin/rimix

echo "Installation complete!"
echo "Type 'rimix' from anywhere in Termux to run your tool."
