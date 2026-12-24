function problema_de_practica_9_7()
  % Problema de práctica 9.7 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 384): una ecuación integrodiferencial.
  % 2 dv/dt + 5v + 10∫v dt = 20 cos(5t − 30°). Con d/dt → jω e ∫ → 1/jω, a ω = 5 rad/s:
  % V (5 + j10 − j2) = 20∠−30°.
  %
  % Respuesta del libro: v(t) = 2.12 cos(5t − 88°) V.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 5;
  coeficiente = 2j * omega + 5 + 10 / (1j * omega);   % 5 + j8
  imprimir_fasor('coeficiente', coeficiente, '');
  imprimir_fasor('V', fasor(20, -30) / coeficiente, ' V');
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
