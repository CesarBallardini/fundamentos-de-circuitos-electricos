function problema_de_practica_12_8()
  % Problema de práctica 12.8 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 525): dos cargas a 840 V y fp unitario.
  % S1 = VL²/Z1*, S2 = 48 + j36 kVA; Qc = Q/3 por capacitor, C = Qc/(ω VL²); IL = P/(sqrt(3) VL).
  % Respuesta del libro: a) 56.47 + j47.29 kVA; b) 15.7 kvar; c) 38.813 A.
  vl = 840; w = 2 * pi * 60;
  s = vl^2 / conj(30 + 40j) + (48e3 + 1j * 48e3 * tan(acos(0.8)));
  qc = imag(s) / 3;
  imprimir_fasor('S', s / 1e3, 'kVA');
  printf('fp = %.6g\n', real(s) / abs(s));
  printf('Qc por capacitor = %.6g kvar\n', qc / 1e3);
  printf('C por capacitor = %.6g µF\n', qc / (w * vl^2) * 1e6);
  printf('IL con fp unitario = %.6g A\n', real(s) / (sqrt(3) * vl));
  printf('IL sin el banco = %.6g A\n', abs(s) / (sqrt(3) * vl));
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
