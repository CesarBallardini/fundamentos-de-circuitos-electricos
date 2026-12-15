function ejemplo_9_9()
  % Ejemplo 9.9 (Alexander y Sadiku, 3.ª ed., sección 9.5, p. 389): un circuito RC serie.
  % Figura 9.16: 10∠0° V, 5 Ω y 0.1 F en serie a 4 rad/s: I = Vs/(5 + Zc) y V = I Zc.
  % Respuesta del libro: i = 1.789 cos(4t + 26.57°) A, v = 4.47 cos(4t - 63.43°) V.
  omega = 4;
  Zc = 1 / (1j * omega * 0.1);   % -j2.5 Ω
  I = 10 / (5 + Zc);
  imprimir_fasor('I', I, ' A');
  imprimir_fasor('V', I * Zc, ' V');
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo la forma polar «nombre = módulo∠ángulo° unidad».
  % Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0.
  a = real(z);
  b = imag(z);
  if abs(a) < 1e-9 * abs(z), a = 0; end
  if abs(b) < 1e-9 * abs(z), b = 0; end
  printf('%s = %.6g%+.6gj%s\n', nombre, a, b, unidad);
  printf('%s = %.6g∠%.6g°%s\n', nombre, abs(complex(a, b)), angle(complex(a, b)) * 180 / pi, unidad);
end
