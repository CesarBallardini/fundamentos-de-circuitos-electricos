function problema_de_practica_12_15()
  % Problema de práctica 12.15 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 540): lecturas con una delta.
  % Ip = VL/|Zp|, IL = sqrt(3) Ip; P1 = VL IL cos(θ + 30°), P2 = VL IL cos(θ − 30°); QT = sqrt(3) (P2 − P1).
  % Respuesta del libro: 6.166 kW, 0.8021 kW, 6.968 kW, −9.291 kvar (con IL = 15.24 A).
  vl = 440; zp = 30 - 40j;
  ip = vl / abs(zp);
  il = sqrt(3) * ip;
  theta = angle(zp);
  p1 = vl * il * cos(theta + pi / 6);
  p2 = vl * il * cos(theta - pi / 6);
  printf('P1 = %.6g W\n', p1);
  printf('P2 = %.6g W\n', p2);
  printf('PT = %.6g W\n', p1 + p2);
  printf('QT = %.6g var\n', sqrt(3) * (p2 - p1));
  printf('QT por la impedancia = %.6g var\n', 3 * ip^2 * imag(zp));
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo el módulo y el ángulo; una parte menor que 1e-9 del módulo es 0.
  x = [real(z), imag(z)];
  x(abs(x) <= 1e-9 * abs(z)) = 0;
  u = '';
  if ~isempty(unidad), u = [' ' unidad]; end
  ancho = sum(double(nombre) < 128 | double(nombre) >= 192);   % caracteres, no bytes (UTF-8)
  printf('%s = %.6g%+.6gj%s\n', nombre, x(1), x(2), u);
  printf('%s = %.6g%s ∠ %.6g°\n', blanks(ancho), abs(z), u, atan2(x(2), x(1)) * 180 / pi);
end
