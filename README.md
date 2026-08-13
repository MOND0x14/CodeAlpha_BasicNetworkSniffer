# CodeAlpha Basic Network Sniffer

A Python-based network sniffer developed as part of the CodeAlpha Cyber Security Internship.

## Project Overview

This project captures and analyzes network packets using Python and Scapy.

The program displays useful packet information such as:

- Source IP address
- Destination IP address
- Protocol
- Source and destination ports
- Packet size
- Capture time
- Limited payload information

## Technologies Used

- Python 3
- Scapy
- Kali Linux

## Features

- Captures network packets from the eth0 interface
- Identifies TCP and UDP traffic
- Displays source and destination IP addresses
- Displays source and destination ports
- Shows packet size and capture time
- Handles non-IP packets
- Displays limited payload information when available

## Installation

Clone the repository using:

git clone https://github.com/MOND0x14/CodeAlpha_BasicNetworkSniffer.git

Then enter the project directory:

cd CodeAlpha_BasicNetworkSniffer

Install the required dependency:

pip3 install -r requirements.txt

## Usage

Run the sniffer with administrator privileges:

sudo python3 network_sniffer.py

The program captures 20 packets from the eth0 interface and displays their information.

## Project Structure

- network_sniffer.py — Main network sniffer program
- requirements.txt — Required Python dependency
- README.md — Project documentation

## Internship Task

This project was developed as part of the CodeAlpha Cyber Security Internship.
