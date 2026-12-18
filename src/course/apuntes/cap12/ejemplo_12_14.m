function ejemplo_12_14()
  % Ejemplo 12.14 (Alexander y Sadiku, 3.ª ed., sección 12.10, pp. 538–539): potencias e impedancia con dos wattímetros.
  % PT = P1 + P2; QT = sqrt(3) (P2 - P1); θ = atan(QT/PT); Ip = Pp/(VL fp); Zp = VL/Ip a θ.
  % Respuesta del libro: PT = 3660 W, Pp = 1220 W; QT = 935.3 var, Qp = 311.77 var; θ = 14.33°, fp = 0.9689 en atraso; Ip = 5.723 A; Zp = 38.44∠14.33° Ω.
  p1 = 1560; p2 = 2100; vl = 220;
  pt = p1 + p2;
  qt = sqrt(3) * (p2 - p1);
  theta = atan(qt / pt) * 180 / pi;
  fp = cos(theta * pi / 180);
  ip = pt / 3 / (vl * fp);                    % en la delta, Vp = VL
  printf('PT = %.6g W\n', pt);
  printf('Pp = %.6g W\n', pt / 3);
  printf('QT = %.6g var\n', qt);
  printf('Qp = %.6g var\n', qt / 3);
  printf('θ = %.6g °\n', theta);
  printf('fp = %.6g\n', fp);
  printf('Ip = %.6g A\n', ip);
  imprimir_fasor('Zp', fasor(vl / ip, theta), 'Ω');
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
