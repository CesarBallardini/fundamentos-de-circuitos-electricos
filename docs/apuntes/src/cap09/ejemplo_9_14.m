function ejemplo_9_14()
  % Ejemplo 9.14 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 398): un desfasador RL de dos etapas.
  % Figura 9.35 a 2 kHz: V1/Vi = Z/(Z + 150) con Z = j125.7 || (100 + j62.83), y Vo/V1 = j62.83/(100 + j62.83).
  % Respuesta del libro: Vo = 0.1906∠100° Vi.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  omega = 2 * pi * 2e3;
  ZL1 = 1j * omega * 10e-3; ZL2 = 1j * omega * 5e-3;
  Z = par([ZL1, 100 + ZL2]);    % lo que ve V1 hacia la derecha
  H = Z / (Z + 150) * ZL2 / (100 + ZL2);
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
