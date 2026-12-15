function problema_10_52()
  % Problema 10.52 (Alexander y Sadiku, 3.ª ed., sección 10.5): transformaciones de fuentes y división de corriente.
  % Transformaciones de fuentes sucesivas y división de corriente.
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Zeq = par(2 + 4i, 6);
  Veq = 60/(2 + 4i) * Zeq;
  Za = Zeq - 2i;
  I_total = Veq/Za + 5i;                      % las dos fuentes de corriente en paralelo
  Ix = I_total * par(Za, 4 - 3i) / (4 - 3i);
  printf('Ix = %.6g%+.6gj A\n', partes(Ix));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
