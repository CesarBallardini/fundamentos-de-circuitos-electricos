function ejemplo_10_13()
  % Ejemplo 10.13 (Alexander y Sadiku, 3.ª ed., sección 10.8, pp. 433–434): análisis de ca con una fuente dependiente.
  % Dos ecuaciones nodales, en A y en O (w = 1000 rad/s); Io en mA.
  % Respuesta del libro: Vo = 1.55∠−95.18° V, Io = 3.264∠−37.43° mA (errata: 3.264∠−3.74° mA; el listado
  % imprime −3.743E+01 por −3.743E+00).
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  w = 1000;                                   % rad/s
  Vs = pol(8, -40);                           % 8 sen(1000t + 50°) = 8 cos(1000t - 40°)
  YC = 1i*w*2e-6;                             % -j500 Ω
  YL = 1/(1i*w*50e-3);                        % j50 Ω
  A = [1/4e3 + YC + YL,  -YL;                 % nodo A
       -YL - 0.5*YC,     YL + 1/2e3];         % nodo O (entra 0.5 io = 0.5 YC VA)
  x = A \ [Vs/4e3; 0];
  Vo = x(2);
  Io_mA = YC * x(1) * 1e3;
  printf('Vo = %.6g%+.6gj V\n', partes(Vo));
  printf('Io = %.6g%+.6gj mA\n', partes(Io_mA));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
