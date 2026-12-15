function problema_10_76()
  % Problema 10.76 (Alexander y Sadiku, 3.ª ed., sección 10.7): seguidor con realimentación por un resistor.
  % Incógnitas [VM; Vo] (VP = Vo); Io en mA.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Vs = pol(2, 30);
  A = [1/10e3,                      -(1/10e3 + 1/(-2e3i));   % nodo P (VP = Vo)
       1/(-4e3i) + 1/10e3 + 1/20e3, -(1/10e3 + 1/20e3)];     % nodo M
  x = A \ [0; Vs/(-4e3i)];
  Vo = x(2);
  Io_mA = (x(1) - Vo) / 20e3 * 1e3;
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
  printf('Io = %.6g%+.6gi mA\n', partes(Io_mA));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
