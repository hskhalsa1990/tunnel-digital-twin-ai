// Edge device: moving average with strain alert.
#include <deque>
#include <iostream>
#include <numeric>

int main() {
    std::deque<double> window;
    double value;
    while (std::cin >> value) {
        window.push_back(value);
        if (window.size() > 5) window.pop_front();
        double avg = std::accumulate(window.begin(), window.end(), 0.0) / window.size();
        std::cout << avg << (avg > 160 ? " ALERT" : " OK") << '\n';
    }
}
