function ejemplo_10_8()
  % Ejemplo 10.8 (Alexander y Sadiku, 3.ª ed., sección 10.6, pp. 426–428): equivalente de Thevenin de un puente.
  % Zth con la fuente en corto; Vth como diferencia de dos divisores.
  % Respuesta del libro: Zth = 6.48 − j2.64 Ω, Vth = 37.95∠220.31° V (es decir, 37.95∠−139.69° V).
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Vs = pol(120, 75);
  Zth = par(-6i, 8) + par(4, 12i);
  Ve = Vs * 8 / (8 - 6i);
  Vc = Vs * 12i / (4 + 12i);
  Vth = Ve - Vc;
  printf('Zth = %.6g%+.6gi Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gi V\n', partes(Vth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
