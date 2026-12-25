function propio_12_6()
  % Ejemplo propio 12.6: una carga desbalanceada de cuatro hilos y el neutro cortado (datos supuestos).
  % 220/380 V, 50 Hz, abc; 4.4 kW en a, 2.2 kW en b, 3.3 kVA con fp 0.8 en c, entre fase y neutro.
  % Resultado de los apuntes: In = 17.91∠20.36° A; neutro cortado: VNn = 91.75∠32.45° V, VBN = 304.3∠−128.01° V.
  v = fasor(220, [0, -120, 120]);
  z = [220^2 / 4400, 220^2 / 2200, fasor(220^2 / 3300, acosd(0.8))];
  i = v ./ z;
  y = 1 ./ z;
  v_nn = sum(v .* y) / sum(y);
  vc = v - v_nn;
  ic = vc .* y;
  pc = real(vc .* conj(ic));
  imprimir_fasor('ZC', z(3), 'Ω');
  imprimir_fasor('Ia', i(1), 'A');
  imprimir_fasor('Ib', i(2), 'A');
  imprimir_fasor('Ic', i(3), 'A');
  imprimir_fasor('In', sum(i), 'A');
  imprimir_fasor('S con neutro', sum(v .* conj(i)), 'VA');
  imprimir_fasor('VNn', v_nn, 'V');
  imprimir_fasor('VAN con el neutro cortado', vc(1), 'V');
  imprimir_fasor('VBN con el neutro cortado', vc(2), 'V');
  imprimir_fasor('VCN con el neutro cortado', vc(3), 'V');
  printf('|Ia| con el neutro cortado = %.6g A\n', abs(ic(1)));
  printf('|Ib| con el neutro cortado = %.6g A\n', abs(ic(2)));
  printf('|Ic| con el neutro cortado = %.6g A\n', abs(ic(3)));
  printf('Pa con el neutro cortado = %.6g W\n', pc(1));
  printf('Pb con el neutro cortado = %.6g W\n', pc(2));
  printf('Pc con el neutro cortado = %.6g W\n', pc(3));
  imprimir_fasor('S con el neutro cortado', sum(vc .* conj(ic)), 'VA');
  printf('|VAB| con el neutro cortado = %.6g V\n', abs(vc(1) - vc(2)));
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
