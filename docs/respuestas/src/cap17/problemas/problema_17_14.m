function problema_17_14()
  % Problema 17.14 (Alexander y Sadiku, 3.ª ed., sección 17.2): 2 + Σ 10/(n³ + 1) cos(2nt + nπ/4) en senos y cosenos.
  % cos(x + th) = cos th cos x - sen th sen x, con x = 2nt y th = n pi/4.
  T = pi;   % período [s]
  c0 = 2;   % valor medio (cd)
  cn = @(n) 10 ./ (n.^3 + 1) .* exp(1j * n * pi / 4) / 2;   % coeficientes complejos (n >= 1)
  an = @(n) 2 * real(cn(n));
  bn = @(n) -2 * imag(cn(n));
  printf('f(t) = %s\n', '$2 + \displaystyle\sum_{n=1}^{\infty}\dfrac{10}{n^3 + 1}\left(\cos\dfrac{n\pi}{4}\cos 2nt - \text{sen}\dfrac{n\pi}{4}\,\text{sen}\,2nt\right)$');
  printf('an = %s\n', '$\dfrac{10\cos(n\pi/4)}{n^3 + 1}$');
  printf('bn = %s\n', '$-\dfrac{10\,\text{sen}(n\pi/4)}{n^3 + 1}$');
  printf('a1…a3 = %s\n', texto(limpio(an(1:3))));
  printf('b1…b3 = %s\n', texto(limpio(bn(1:3))));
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
