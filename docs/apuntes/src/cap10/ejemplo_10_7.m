function ejemplo_10_7()
  % Ejemplo 10.7 (Alexander y Sadiku, 3.ª ed., sección 10.5, p. 425): transformación de fuentes.
  % Transformación de fuentes y un divisor de tensión.
  % Respuesta del libro: Vx = 5.519∠−28° V.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Is = pol(20, -90) / 5;                      % -j4 A
  Zp = par(5, 3 + 4i);                        % 2.5 + j1.25 Ω
  Vs = Is * Zp;                               % de vuelta a fuente de tensión: 5 - j10 V
  Vx = Vs * 10 / (Zp + 4 - 13i + 10);
  printf('Vx = %.6g%+.6gi V\n', partes(Vx));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
