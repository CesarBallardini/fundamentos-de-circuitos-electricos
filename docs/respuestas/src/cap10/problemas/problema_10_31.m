function problema_10_31()
  % Problema 10.31 (Alexander y Sadiku, 3.ª ed., sección 10.3): tres mallas en escalera.
  % Tres mallas en sentido horario; Io = I2.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  A = [80 - 40i,  40i,               0;       % malla 1
       40i,       -40i + 60i - 40i,  40i;     % malla 2
       0,         40i,               -40i + 20];   % malla 3
  x = A \ [pol(100, 120); 0; -pol(60, -30)];
  Io = x(2);
  printf('Io = %.6g%+.6gi A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
