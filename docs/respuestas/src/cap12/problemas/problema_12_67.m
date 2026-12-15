function problema_12_67()
  % Problema 12.67 (Alexander y Sadiku, 3.ª ed., sección 12.10): motor y focos en una red de cuatro hilos.
  % W = Pmotor/3 + Pfocos de la fase; In = sum conj(Pfocos/Vfase).
  p_motor = 260e3 * 0.85 / 3;
  focos = [24e3, 15e3, 9e3];
  v = fasor(120, [0 -120 120]);
  w = p_motor + focos;
  printf('a) Wa = %.6g W\n', w(1));
  printf('a) Wb = %.6g W\n', w(2));
  printf('a) Wc = %.6g W\n', w(3));
  imprimir_fasor('b) In', sum(conj(focos ./ v)), 'A');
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
