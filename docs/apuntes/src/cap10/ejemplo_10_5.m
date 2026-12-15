function ejemplo_10_5()
  % Ejemplo 10.5 (Alexander y Sadiku, 3.ª ed., sección 10.4, pp. 421–422): superposición con una frecuencia.
  % Superposición: cada fuente por separado; la suma es la Io del ejemplo 10.3.
  % Respuesta del libro: Io' = −2.353 + j2.353 A, Io'' = −2.647 + j1.176 A, Io = −5 + j3.529 A.
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Z = par(-2i, 8 + 10i);                      % 0.25 - j2.25 Ω
  Io_v = 20i / (4 - 2i + Z);                  % sólo la fuente de j20 V
  Z_lazos = [8 + 8i,  2i,      -10i;          % lazo 1
             2i,      4 - 4i,   2i;           % lazo 2
             0,       0,        1];           % lazo 3: I3 = 5 (fuente de tensión en corto)
  x = Z_lazos \ [0; 0; 5];
  Io_i = -x(2);
  printf('Io con la fuente de tensión = %.6g%+.6gj A\n', partes(Io_v));
  printf('Io con la fuente de corriente = %.6g%+.6gj A\n', partes(Io_i));
  printf('Io = %.6g%+.6gj A\n', partes(Io_v + Io_i));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
