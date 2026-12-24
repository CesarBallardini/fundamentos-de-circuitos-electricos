function problema_de_practica_9_8()
  % Problema de práctica 9.8 (Alexander y Sadiku, 3.ª ed., sección 9.4, p. 386): la corriente de un capacitor.
  % v = 6 cos(100t − 30°) V sobre un capacitor de 50 µF: I = jωC V, con ωC = 5 mS.
  %
  % Respuesta del libro: 30 cos(100t + 60°) mA.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 100; C = 50e-6;
  imprimir_fasor('I', 1j * omega * C * fasor(6, -30) * 1e3, ' mA');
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
