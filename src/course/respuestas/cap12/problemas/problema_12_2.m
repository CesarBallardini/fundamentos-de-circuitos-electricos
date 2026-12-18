function problema_12_2()
  % Problema 12.2 (Alexander y Sadiku, 3.ª ed., sección 12.2): secuencia de una terna y la tensión que falta.
  % Si Vcn adelanta 120° a Van la secuencia es abc; si la atrasa, acb.
  van = fasor(160, 30); vcn = fasor(160, -90);
  if abs(angle(vcn / van) * 180 / pi - 120) < 1e-6
    secuencia = 'abc'; vbn = van * fasor(1, -120);
  else
    secuencia = 'acb'; vbn = van * fasor(1, 120);
  end
  printf('secuencia = %s\n', secuencia);
  imprimir_fasor('Vbn', vbn, 'V');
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
