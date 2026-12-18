function problema_12_70()
  % Problema 12.70 (Alexander y Sadiku, 3.ª ed., sección 12.10): motor medido con dos wattímetros.
  % P = P1 + P2; Q = sqrt(3) (P2 - P1); θ = atan(Q/P); Zp = (240/sqrt(3))/6 a θ.
  p1 = 1200; p2 = -400;
  theta = atan(sqrt(3) * (p2 - p1) / (p1 + p2)) * 180 / pi;
  printf('P = %.6g W\n', p1 + p2);
  printf('Q = %.6g var\n', sqrt(3) * (p2 - p1));
  printf('fp = %.6g\n', cos(theta * pi / 180));
  imprimir_fasor('Zp', fasor(240 / sqrt(3) / 6, theta), 'Ω');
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
