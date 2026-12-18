function ejemplo_9_15()
  % Ejemplo 9.15 (Alexander y Sadiku, 3.ª ed., sección 9.8, pp. 400–401): un puente de ca equilibrado.
  % Figura 9.37 a 2 kHz: Zx = (Z2/Z1) Z3, en MΩ; serie Rx + Cx y paralelo Rp || Cp.
  % Respuesta del libro: Zx = 5.993 - j1.356 MΩ; serie 5.993 MΩ y 58.69 pF; paralelo 6.3 MΩ y 2.857 pF.
  omega = 2 * pi * 2e3;
  Z3 = 1 / (1 / 1.5 + 1j * omega * 12e-12 * 1e6);   % 1.5 MΩ || 12 pF, en MΩ
  Z1 = 1e-3; Z2 = 4.2e-3;                           % 1 kΩ y 4.2 kΩ, en MΩ
  Zx = Z2 / Z1 * Z3;                                % equilibrio: Zx = (Z2/Z1) Z3
  modulo2 = abs(Zx)^2;
  imprimir_fasor('Zx', Zx, ' MΩ');
  printf('Rx serie = %.6g MΩ\n', real(Zx));
  printf('Cx serie = %.6g pF\n', -1 / (omega * imag(Zx) * 1e6) * 1e12);
  printf('Rx paralelo = %.6g MΩ\n', modulo2 / real(Zx));
  printf('Cx paralelo = %.6g pF\n', -imag(Zx) / (omega * modulo2 * 1e6) * 1e12);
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
