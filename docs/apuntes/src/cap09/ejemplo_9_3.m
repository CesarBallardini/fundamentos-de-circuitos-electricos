function ejemplo_9_3()
  % Ejemplo 9.3 (Alexander y Sadiku, 3.ª ed., sección 9.3, pp. 381–382): operaciones con números complejos.
  % a) sqrt(40∠50° + 20∠-30°), raíz principal; b) (10∠-30° + 3 - j4)/[(2 + j4)(3 - j5)*].
  % Respuesta del libro: a) 6.91∠12.81°; b) 0.565∠-160.13°.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  a = sqrt(fasor(40, 50) + fasor(20, -30));
  b = (fasor(10, -30) + (3 - 4j)) / ((2 + 4j) * conj(3 - 5j));
  imprimir_fasor('a) z', a, '');
  imprimir_fasor('b) z', b, '');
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
