function varargout = practica_3_10()
  % Problema de practica 3.10 (Alexander y Sadiku, 3.a ed., seccion 3.8): tensiones de nodo (figura 3.33).
  % Planteo MNA: incognitas [v1; v2; v3; iV].
  % El libro imprime V1 = 240 V, pero la LCK en el nodo 1 da V1/30 + V1/60 + 2 = 0: V1 = -40 V (errata).
  % V2 = 57.14 V y V3 = 200 V coinciden con el libro.
  A = [ 1/30 + 1/60, 0,                   0,      0;    % nodo 1 (salen 2 A por la fuente)
        0,           1/50 + 1/25 + 1/100, -1/100, 0;    % nodo 2 (entran 2 A)
        0,          -1/100,               1/100,  1;    % nodo 3
        0,           0,                   1,      0];   % fuente: v3 = 200
  b = [-2; 2; 0; 200];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3); iV = x(4);
  P = [v1^2/30, v1^2/60, v2^2/50, v2^2/25, (v2 - v3)^2/100, (v1 - v2)*2, v3*iV];
  r = struct('A', A, 'b', b, 'v1', v1, 'v2', v2, 'v3', v3, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('V1 = %.4f V\nV2 = %.4f V\nV3 = %.4f V\n', v1, v2, v3);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = practica_3_10();
%! assert(r.v1, -40, 1e-9);
%! assert(r.v2, 57.14, 5e-3);
%! assert(r.v3, 200, 1e-9);
%! assert(r.sumaP, 0, 1e-9);
