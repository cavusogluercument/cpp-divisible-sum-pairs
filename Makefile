
# Compiler configuration
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -Wpedantic -O2

# Source file
SRC = src/divisible_sum_pairs.cpp

# Platform-specific configuration
ifeq ($(OS),Windows_NT)
    TARGET = divisible_sum_pairs.exe
    RUN = .\$(TARGET)
    CLEAN = if exist $(TARGET) del /Q $(TARGET)
else
    TARGET = divisible_sum_pairs
    RUN = ./$(TARGET)
    CLEAN = rm -f $(TARGET)
endif

# Default build target
all: $(TARGET)

# Compile the application
$(TARGET): $(SRC)
	$(CXX) $(CXXFLAGS) $(SRC) -o $(TARGET)

# Build and run the application
run: $(TARGET)
	$(RUN)

# Run automated functional tests
test: $(TARGET)
	python tests/test_divisible_sum_pairs.py

# Remove generated executable
clean:
	$(CLEAN)

.PHONY: all run test clean
