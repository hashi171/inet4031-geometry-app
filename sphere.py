import math

def volume(radius: float) -> float:
    """Return the volume of a sphere with the given radius."""
    return (4.0 / 3.0) * math.pi * (radius ** 3)

def main():
    print("Sphere Volume Calculator")
    r_str = input("Enter radius: ")
    try:
        r = float(r_str)
    except ValueError:
        print("Please enter a valid number.")
        return

    vol = volume(r)
    print(f"Volume of a sphere with radius {r} is {vol:.3f}")

if __name__ == "__main__":
    main()
