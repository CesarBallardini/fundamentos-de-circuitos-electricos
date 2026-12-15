function problema_17_15()
  % Problema 17.15 (Alexander y Sadiku, 3.ª ed., sección 17.2): serie de cosenos y senos en forma de amplitud y fase.
  % An fase phi_n = an - j bn; en forma de seno, theta_n = phi_n + 90.
  T = pi / 5;   % período [s]
  c0 = 10;   % valor medio (cd)
  cn = @(n) (4 ./ (n.^2 + 1) - 1j ./ n.^3) / 2;   % coeficientes complejos (n >= 1)
  printf('An = %s\n', '$\sqrt{\dfrac{16}{(n^2 + 1)^2} + \dfrac{1}{n^6}}$');
  printf('a) φn = %s\n', '$-\tan^{-1}\dfrac{n^2 + 1}{4n^3}$, con $f = 10 + \sum A_n\cos(10nt + \phi_n)$');
  printf('b) θn = %s\n', '$\tan^{-1}\dfrac{4n^3}{n^2 + 1}$, con $f = 10 + \sum A_n\,\text{sen}(10nt + \theta_n)$');
  printf('A1…A3 = %s\n', texto(limpio(2 * abs(cn(1:3)))));
  printf('a) φ1…φ3 = %s °\n', texto(limpio(angle(cn(1:3)) * 180 / pi)));
  printf('b) θ1…θ3 = %s °\n', texto(limpio(angle(cn(1:3)) * 180 / pi + 90)));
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
