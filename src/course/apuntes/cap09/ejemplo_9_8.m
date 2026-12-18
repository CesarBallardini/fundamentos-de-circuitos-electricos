function ejemplo_9_8()
  % Ejemplo 9.8 (Alexander y Sadiku, 3.ª ed., sección 9.4, p. 386): corriente de un inductor.
  % 12∠45° V sobre j omega L = j6 Ω: I = V/(j omega L).
  % Respuesta del libro: i = 2 cos(60t - 45°) A.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 60; L = 0.1;
  I = fasor(12, 45) / (1j * omega * L);
  imprimir_fasor('I', I, ' A');
  printf('Im = %.6g A\n', abs(I));
  printf('φ = %.6g °\n', angle(I) * 180 / pi);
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
