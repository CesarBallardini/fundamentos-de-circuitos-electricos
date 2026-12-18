function problema_12_81()
  % Problema 12.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): cuatro cargas a 480 V.
  % S = suma de las cargas; Ia = conj(S/3/VAN); Van = VAN + Ia Zl.
  s = 150e3 * fasor(1, -acos(0.8) * 180 / pi) + 100e3 + 200e3 * fasor(1, acos(0.6) * 180 / pi) + (80e3 + 95e3j);
  vcarga = 480 / sqrt(3);
  ia = conj(s / 3 / vcarga);
  imprimir_fasor('S cargas', s, 'VA');
  printf('VL fuente = %.6g V\n', sqrt(3) * abs(vcarga + ia * (0.02 + 0.05j)));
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
