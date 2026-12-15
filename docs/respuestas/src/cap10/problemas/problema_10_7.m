function problema_10_7()
  % Problema 10.7 (Alexander y Sadiku, 3.ª ed., sección 10.2): un nodo con dos fuentes.
  % LCK en el nodo V.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Vs = pol(120, -15);
  Is = pol(6, 30);
  Zs = 40 + 20i;
  V = (Vs/Zs - Is) / (1/Zs + 1/(-30i) + 1/50);   % LCK en el nodo V
  printf('V = %.6g%+.6gj V\n', partes(V));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
