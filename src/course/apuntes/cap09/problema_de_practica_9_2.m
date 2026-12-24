function problema_de_practica_9_2()
  % Problema de práctica 9.2 (Alexander y Sadiku, 3.ª ed., sección 9.2, p. 376): el desfase entre dos corrientes.
  % i1 = −4 sen(377t + 25°) e i2 = 5 cos(377t − 40°). En coseno con amplitud positiva,
  % −sen x = cos(x + 90°) da i1 = 4 cos(377t + 115°); el ángulo de I1/I2 es lo que i1 adelanta a i2.
  %
  % Respuesta del libro: 155°, i1 adelanta a i2.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  I1 = -fasor(4, 25 - 90);     % -4 sen(377t + 25°) = -4 cos(377t - 65°)
  I2 = fasor(5, -40);
  imprimir_fasor('I1', I1, '');
  imprimir_fasor('I2', I2, '');
  printf('adelanto de i1 sobre i2 = %.6g °\n', angle(I1 / I2) * 180 / pi);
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
