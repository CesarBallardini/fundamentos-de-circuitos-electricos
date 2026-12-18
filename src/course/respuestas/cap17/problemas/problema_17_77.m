function problema_17_77()
  % Problema 17.77 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): período, promedio y valor eficaz.
  % w0 = mcd(4, 6, 8); Vef^2 = a0^2 + sum(an^2 + bn^2)/2.
  an = [10 8 6];      % cos 4t, 6t, 8t
  bn = [-5 -3 -1];    % sen 4t, 6t, 8t
  w0 = gcd(gcd(4, 6), 8);
  printf('a) T = %s s\n', texto(2 * pi / w0));
  printf('b) Vprom = %s V\n', texto(-2));
  printf('c) Vef = %s V\n', texto(sqrt((-2)^2 + sum(an.^2 + bn.^2) / 2)));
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
