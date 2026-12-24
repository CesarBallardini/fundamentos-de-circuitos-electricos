function problema_de_practica_9_15()
  % Problema de práctica 9.15 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 402): un puente equilibrado a 6 MHz.
  % Figura 9.37: Z1 = 4.8 kΩ, Z2 = 10 Ω en serie con 0.25 µH, Z3 = 12 kΩ, f = 6 MHz. El equilibrio,
  % Zx = (Z3/Z1)·Z2 = 2.5·Z2, da Rx = Re Zx y Lx = Im Zx/ω. Con Vs = 10 V (dato supuesto), V1 (sobre Z2) y V2
  % (sobre Zx) resultan iguales: el puente queda equilibrado.
  %
  % Respuesta del libro: un resistor de 25 Ω en serie con un inductor de 0.625 µH.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 2 * pi * 6e6;
  Z1 = 4.8e3; Z3 = 12e3;
  Z2 = 10 + 1j * omega * 0.25e-6;
  Zx = Z3 / Z1 * Z2;
  Vs = 10;                      % dato supuesto: el equilibrio no depende de la fuente
  imprimir_fasor('Zx', Zx, ' Ω');
  printf('Rx = %.6g Ω\n', real(Zx));
  printf('Lx = %.6g µH\n', imag(Zx) / omega * 1e6);
  imprimir_fasor('V1', Z2 / (Z1 + Z2) * Vs, ' V');
  imprimir_fasor('V2', Zx / (Z3 + Zx) * Vs, ' V');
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
