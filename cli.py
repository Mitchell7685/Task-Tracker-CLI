import argparse

parser = argparse.ArgumentParser()

parser.add_argument('greeting', help='The greeting message is displayed')

args = parser.parse_args()
print(args.greeting)