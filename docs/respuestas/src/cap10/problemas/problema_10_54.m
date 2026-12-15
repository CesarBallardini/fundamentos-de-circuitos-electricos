function problema_10_54()
  % Problema 10.54 (Alexander y Sadiku, 3.ª ed., sección 10.5): el problema 10.7 por transformación de fuentes.
  % Transformación de fuentes: una corriente neta sobre tres impedancias en paralelo.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Zs = 40 + 20i;
  I_neta = pol(120, -15)/Zs - pol(6, 30);
  V = I_neta / (1/Zs + 1/(-30i) + 1/50);
  printf('V = %.6g%+.6gi V\n', partes(V));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
