function ejemplo_9_6()
  % Ejemplo 9.6 (Alexander y Sadiku, 3.ª ed., sección 9.3, pp. 383–384): suma de dos senoides con fasores.
  % 4 cos(wt + 30°) + 5 sen(wt - 20°): suma de fasores 4∠30° + 5∠-110°.
  % Respuesta del libro: i = 3.218 cos(ωt - 56.97°) A.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  I = fasor(4, 30) + fasor(5, -20 - 90);   % sen x = cos(x - 90°)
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
