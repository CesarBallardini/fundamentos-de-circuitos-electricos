function problema_12_66()
  % Problema 12.66 (Alexander y Sadiku, 3.ª ed., sección 12.10): estrella resistiva con tres wattímetros.
  % Con neutro, I = Vfase/R; In = -(I1 + I2 + I3); W = Re(Vfase conj(I)).
  vp = 208 / sqrt(3);
  v = fasor(vp, [0 -120 120]);
  il = v ./ [48, 40, 60];
  w = real(v .* conj(il));
  printf('a) Vp = %.6g V\n', vp);
  imprimir_fasor('b) I1', il(1), 'A');
  imprimir_fasor('b) I2', il(2), 'A');
  imprimir_fasor('b) I3', il(3), 'A');
  imprimir_fasor('b) In', -sum(il), 'A');
  printf('c) W1 = %.6g W\n', w(1));
  printf('c) W2 = %.6g W\n', w(2));
  printf('c) W3 = %.6g W\n', w(3));
  printf('d) P = %.6g W\n', sum(w));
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
