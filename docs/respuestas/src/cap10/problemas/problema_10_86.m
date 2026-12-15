function problema_10_86()
  % Problema 10.86 (Alexander y Sadiku, 3.ª ed., sección 10.8): tensiones de nodo con dos fuentes.
  % Incógnitas [V2; V3]; V1 es la fuente.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  V1 = pol(60, 30);
  A = [1/(10i) + 1/(-4i) + 1/(10i),  -1/(10i);              % nodo 2
       -1/(10i),                     1/(10i) + 1/(-4i) + 1/8];   % nodo 3
  x = A \ [V1/(10i); V1/8 + 4];
  V2 = x(1);
  V3 = x(2);
  printf('V1 = %.6g%+.6gi V\n', partes(V1));
  printf('V2 = %.6g%+.6gi V\n', partes(V2));
  printf('V3 = %.6g%+.6gi V\n', partes(V3));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
