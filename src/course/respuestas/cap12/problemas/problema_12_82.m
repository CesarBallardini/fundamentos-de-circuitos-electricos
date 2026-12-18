function problema_12_82()
  % Problema 12.82 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): estrella y delta a 2400 V.
  % S = Sestrella + 3 VL^2/conj(ZΔ); Ia = conj(S/3/VAN); Van = VAN + Ia Zl.
  s = 400e3 * fasor(1, acos(0.8) * 180 / pi) + 3 * 2400^2 / conj(10 + 8j);
  vcarga = 2400 / sqrt(3);
  ia = conj(s / 3 / vcarga);
  printf('VL fuente = %.6g V\n', sqrt(3) * abs(vcarga + ia * (2 + 6j)));
  imprimir_fasor('S cargas', s, 'VA');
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
