function problema_de_practica_9_11()
  % Problema de práctica 9.11 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 394): un divisor de tensión.
  % Figura 9.27: 10 cos(10t + 75°) V alimenta 0.5 H en paralelo con 10 Ω, en serie con 1/20 F, sobre el que
  % se toma vo. A ω = 10 rad/s: j5 ∥ 10 = 2 + j4 Ω y el capacitor −j2 Ω; Vo = −j2/(2 + j4 − j2) · Vs.
  %
  % Respuesta del libro: vo(t) = 7.071 cos(10t − 60°) V.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 10;
  ZL = 1j * omega * 0.5;          % j5 Ω
  Zp = ZL * 10 / (ZL + 10);       % 2 + j4 Ω
  Zc = 1 / (1j * omega / 20);     % -j2 Ω
  imprimir_fasor('Zp', Zp, ' Ω');
  imprimir_fasor('Vo', Zc / (Zp + Zc) * fasor(10, 75), ' V');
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
