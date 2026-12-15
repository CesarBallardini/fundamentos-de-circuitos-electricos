function problema_17_1()
  % Problema 17.1 (Alexander y Sadiku, 3.ª ed., sección 17.2): periodicidad de siete funciones.
  % T = 2 pi / w0, con w0 el máximo común divisor de las frecuencias (en múltiplos de pi para a y e).
  w0_a = pi * gcd(gcd(1, 3), 5);   % cos(pi t), cos(3 pi t) y cos(5 pi t)
  w0_c = gcd(7, 1);                % sen 3t cos 4t = (sen 7t - sen t)/2
  w0_d = 2;                        % cos^2 t = (1 + cos 2t)/2
  w0_e = pi * gcd(4, 6) / 10;      % 0.4 pi y 0.6 pi
  printf('a) T = %s s\n', texto(2 * pi / w0_a));
  printf('b) = %s\n', 'no es periódica');
  printf('c) T = %s s\n', texto(2 * pi / w0_c));
  printf('d) T = %s s\n', texto(2 * pi / w0_d));
  printf('e) T = %s s\n', texto(2 * pi / w0_e));
  printf('f) = %s\n', 'periódica con cualquier T: una constante no tiene período fundamental');
  printf('g) = %s\n', 'no es periódica');
  printf('si se exige un período fundamental: f) = %s\n', 'no es periódica');
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
