# Cipher Project

A Python project focused on building and testing cipher cracking techniques.

## Current Features

- Caesar cipher decryption
- Automatic Caesar cipher cracking
- Frequency analysis scoring
- Common English pattern scoring
- Interactive terminal input loop

## How It Works

The program attempts all 26 possible Caesar shifts and scores each result based on:

- English letter frequency
- Common English letter patterns and words

The highest scoring result is selected as the best guess.

## Running the Program

Run the project with:

```bash
python3 main.py