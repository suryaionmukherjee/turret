#include <iostream>

extern "C" {

void hello() {
    std::cout << "Hello from libturret_core.so" << std::endl;
}
double add(double a, double b) {
    return a + b;
}

}

