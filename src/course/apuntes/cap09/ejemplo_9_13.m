function ejemplo_9_13()
  % Ejemplo 9.13 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 397): un desfasador RC de 90°.
  % Figura 9.33: dos divisores en cadena, V1/Vi = Z/(Z - j20) con Z = 20 || (20 - j20), y Vo/V1 = 20/(20 - j20).
  % Respuesta del libro: Vo = (1/3)∠90° Vi.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  R = 20; Zc = -20j;
  Z = par([R, R + Zc]);    % lo que ve V1 hacia la derecha
  H = Z / (Z + Zc) * R / (R + Zc);
  imprimir_fasor('Vo/Vi', H, '');
  printf('adelanto = %.6g °\n', angle(H) * 180 / pi);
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
