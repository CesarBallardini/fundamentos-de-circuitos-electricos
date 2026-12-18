function problema_9_80()
  % Problema 9.80 (Alexander y Sadiku, 3.ª ed., sección 9.8): un desfasador RL con resistor variable.
  % Vo = Vi j omega L/(R + 50 + j omega L); 45° cuando R + 50 = omega L.
  X = 2 * pi * 60 * 0.2;   % omega L
  imprimir_fasor('a) Vo', 120 * 1j * X / (150 + 1j * X), ' V');
  imprimir_fasor('b) Vo', 120 * 1j * X / (50 + 1j * X), ' V');
  printf('c) R = %.6g Ω\n', X - 50);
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
