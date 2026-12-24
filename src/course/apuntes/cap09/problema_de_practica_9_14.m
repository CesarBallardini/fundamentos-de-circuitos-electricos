function problema_de_practica_9_14()
  % Problema de práctica 9.14 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 398): un desfasador RL de dos etapas.
  % Figura 9.36 a 5 kHz: 1 mH en serie, 10 Ω en derivación, 2 mH en serie y 50 Ω en derivación, sobre el que se
  % toma la salida. Z = 10 ∥ (j62.83 + 50) es lo que ve el nodo intermedio; Vo/Vi = Z/(j31.42 + Z) · 50/(j62.83 + 50).
  %
  % Respuesta del libro: 0.172, 120.4°, de atraso.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 2 * pi * 5e3;
  ZL1 = 1j * omega * 1e-3; ZL2 = 1j * omega * 2e-3;
  Z = 10 * (ZL2 + 50) / (10 + ZL2 + 50);
  H = Z / (ZL1 + Z) * 50 / (ZL2 + 50);
  imprimir_fasor('Z', Z, ' Ω');
  imprimir_fasor('Vo', H, ' V');
  printf('atraso = %.6g °\n', -angle(H) * 180 / pi);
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
