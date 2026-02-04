# Makefile for headless-engine-ui Fortran engine

# Compiler
FC = gfortran

# Source file
SRC = allDigitsOdd.f95

# Executable
EXE = allDigitsOdd

# Default target: build executable
all: $(EXE)

# Compile rule
$(EXE): $(SRC)
	$(FC) $(SRC) -o $(EXE)

# Clean build artifacts
clean:
	rm -f $(EXE)

# Rebuild from scratch
rebuild: clean all
