function problema_de_practica_9_3()
  % Problema de práctica 9.3 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 382): operaciones con complejos.
  % a) [(5 + j2)(−1 + j4) − 5∠60°]*; b) (10 + j5 + 3∠40°)/(−3 + j4) + 10∠30°.
  %
  % Respuesta del libro: a) −15.5 − j13.67; b) 8.293 + j2.2.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  a = conj((5 + 2j) * (-1 + 4j) - fasor(5, 60));
  b = (10 + 5j + fasor(3, 40)) / (-3 + 4j) + fasor(10, 30);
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
