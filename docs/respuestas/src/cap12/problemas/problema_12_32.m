function problema_12_32()
  % Problema 12.32 (Alexander y Sadiku, 3.ª ed., sección 12.7): estrella de 5 kW por fase con fp 0.5.
  % ZY = Vp^2/conj(Sfase); Ia = Van/ZY con Van = Vab/(sqrt(3) a 30°).
  van = 240 / fasor(sqrt(3), 30);
  z = abs(van)^2 / conj(5000 / 0.5 * fasor(1, 60));
  il = van / z * fasor(1, [0 -120 120]);
  imprimir_fasor('a) ZY', z, 'Ω');
  imprimir_fasor('b) Ia', il(1), 'A');
  imprimir_fasor('b) Ib', il(2), 'A');
  imprimir_fasor('b) Ic', il(3), 'A');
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
