function problema_de_practica_12_14()
  % Problema de práctica 12.14 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 539): la carga a partir de dos lecturas.
  % PT = P1 + P2; QT = sqrt(3) (P2 − P1); IL = ST/(sqrt(3) VL); Zp = (VL/sqrt(3))/IL a θ.
  % Respuesta del libro: a) 240 W; b) 2355.6 var; c) 0.1014; d) 18.25∠84.18° Ω, inductiva (el cálculo da 18.27 Ω).
  p1 = -560; p2 = 800; vl = 208;
  pt = p1 + p2;
  qt = sqrt(3) * (p2 - p1);
  theta = atan2(qt, pt);
  il = hypot(pt, qt) / (sqrt(3) * vl);
  printf('PT = %.6g W\n', pt);
  printf('QT = %.6g var\n', qt);
  printf('fp = %.6g\n', cos(theta));
  imprimir_fasor('Zp', fasor(vl / sqrt(3) / il, theta * 180 / pi), 'Ω');
  printf('P1 con la impedancia hallada = %.6g W\n', vl * il * cos(theta + pi / 6));
  printf('P2 con la impedancia hallada = %.6g W\n', vl * il * cos(theta - pi / 6));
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
