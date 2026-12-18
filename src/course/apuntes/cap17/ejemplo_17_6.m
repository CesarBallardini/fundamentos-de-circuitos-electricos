function ejemplo_17_6()
  % Ejemplo 17.6 (Alexander y Sadiku, 3.ª ed., sección 17.4, pp. 775–776): la onda cuadrada en un circuito RL.
  % Vo = Vs j 2 n pi/(5 + j 2 n pi), Vs = (2/(n pi))/-90 para n impar.
  % Respuesta del libro: An = 4/sqrt(25 + 4 n^2 pi^2), phi_n = -atan(2 n pi/5).
  R = 5; L = 2;
  n = [1 3 5 7];
  w = n * pi;
  vs = 2 ./ (n * pi) .* exp(-1j * pi / 2);
  vo = vs .* (1j * w * L) ./ (R + 1j * w * L);
  printf('vo cd = %s V\n', texto(0));   % en cd la bobina es un cortocircuito
  for k = 1:4
    printf('A%d = %s V\n', n(k), texto(abs(vo(k))));
    printf('φ%d = %s °\n', n(k), texto(angle(vo(k)) * 180 / pi));
  end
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
