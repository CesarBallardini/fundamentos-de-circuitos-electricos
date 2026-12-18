function problema_10_39()
  % Problema 10.39 (Alexander y Sadiku, 3.ª ed., sección 10.3): tres mallas con un puente.
  % Tres mallas en sentido horario: incógnitas [I1; I2; I3].
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  A = [28 - 15i,  -8,      15i;               % malla 1: 20 Ω, -j15 Ω, 8 Ω
       -8,        8 - 9i,  -16i;              % malla 2: 8 Ω, j16 Ω, -j25 Ω
       15i,       -16i,    10 + 1i];          % malla 3: 10 Ω, j16 Ω, -j15 Ω
  x = A \ [pol(12, 64); 0; 0];
  I1 = x(1); I2 = x(2); I3 = x(3);
  Ix = I1 - I2;
  printf('I1 = %.6g%+.6gj A\n', partes(I1));
  printf('I2 = %.6g%+.6gj A\n', partes(I2));
  printf('I3 = %.6g%+.6gj A\n', partes(I3));
  printf('Ix = %.6g%+.6gj A\n', partes(Ix));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
