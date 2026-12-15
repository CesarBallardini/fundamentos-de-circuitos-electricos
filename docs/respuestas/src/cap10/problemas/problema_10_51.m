function problema_10_51()
  % Problema 10.51 (Alexander y Sadiku, 3.ª ed., sección 10.5): el problema 10.42 por transformación de fuentes.
  % Transformación de fuentes: todo en paralelo en el nodo A.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  V2 = pol(30, 45);
  I1 = 20/(10i); I2 = V2/60;                  % fuentes de corriente equivalentes
  VA = (I1 + I2) / (1/(10i) + 1/50 + 1/(-40i) + 1/60);
  Io = VA/(-40i) + (VA - V2)/60;
  printf('Io = %.6g%+.6gi A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
