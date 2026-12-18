function ejemplo_10_12()
  % Ejemplo 10.12 (Alexander y Sadiku, 3.ª ed., sección 10.7, p. 432): ganancia y desfase de un inversor.
  % Inversor: G = -Zf/Zi.
  % Respuesta del libro: G = 0.434∠130.6°.
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  w = 200;                                    % rad/s
  R1 = 10e3; R2 = 10e3; C1 = 2e-6; C2 = 1e-6;
  Zi = R1 + 1/(1i*w*C1);
  Zf = par(R2, 1/(1i*w*C2));
  G = -Zf / Zi;
  printf('G = %.6g%+.6gj\n', partes(G));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
