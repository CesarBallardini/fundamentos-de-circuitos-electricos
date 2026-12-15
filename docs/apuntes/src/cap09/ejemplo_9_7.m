function ejemplo_9_7()
  % Ejemplo 9.7 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 384): una ecuación integrodiferencial con fasores.
  % 4i + 8∫i dt - 3 di/dt = 50 cos(2t + 75°): d/dt -> j omega, ∫ dt -> 1/(j omega).
  % Respuesta del libro: i = 4.642 cos(2t + 143.2°) A.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 2;
  I = fasor(50, 75) / (4 + 8 / (1j * omega) - 3 * 1j * omega);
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
