function problema_17_28()
  % Problema 17.28 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampas de 2 a 0 y de −2 a 0, media onda, T = 2.
  % Media onda: an = 8/(n pi)^2 y bn = 4/(n pi) para n impar.
  T = 2;   % período [s]
  a0 = 0;   % valor medio (cd)
  an = @(n) 8 ./ (n * pi).^2 .* mod(n, 2);   % coeficientes de cos nω0t
  bn = @(n) 4 ./ (n * pi) .* mod(n, 2);   % coeficientes de sen nω0t
  printf('v(t) = %s V\n', '$\displaystyle\sum_{n\ \text{impar}}\left(\dfrac{8}{n^2\pi^2}\cos n\pi t + \dfrac{4}{n\pi}\,\text{sen}\,n\pi t\right)$');
  printf('a1…a5 = %s\n', texto(limpio(an(1:5))));
  printf('b1…b5 = %s\n', texto(limpio(bn(1:5))));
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
