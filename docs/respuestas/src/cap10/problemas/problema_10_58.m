function problema_10_58()
  % Problema 10.58 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalente de Thevenin de una fuente de corriente.
  % Zth con la fuente abierta; Vth = Is Zth.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Zth = par(8 - 6i, 10i);
  Vth = pol(5, 45) * Zth;
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
