function problema_12_56()
  % Problema 12.56 (Alexander y Sadiku, 3.ª ed., sección 12.8): estrella de 440 V con una delta de j10, 20 y −j5 Ω.
  % Vab = sqrt(3) Van a 30°; IAB = Vab/ZAB...; Ia = IAB - ICA; P = |IBC|^2 20; S = sum Vfase conj(I).
  giro = fasor(1, [0 -120 120]);
  vf = 440 * giro;
  vl = 440 * fasor(sqrt(3), 30) * giro;       % Vab, Vbc, Vca
  ifase = vl ./ [10j, 20, -5j];
  il = ifase - ifase([3 1 2]);
  imprimir_fasor('a) Ia', il(1), 'A');
  imprimir_fasor('a) Ib', il(2), 'A');
  imprimir_fasor('a) Ic', il(3), 'A');
  printf('b) P = %.6g W\n', abs(ifase(2))^2 * 20);
  imprimir_fasor('c) S fuente', sum(vf .* conj(il)), 'VA');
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
