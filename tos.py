import sys

def main(arg):
    print(arg)

def test_helloworld():
    """Test function that outputs 'helloworld lala'"""
    result = "helloworld lala"
    print(result)
    return result

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        main("default")


