function varargout = practica_3_3()
  % Problema de practica 3.3 (Alexander y Sadiku, 3.a ed., seccion 3.3): supernodo (figura 3.11).
  % Planteo MNA: incognitas [vs; va; vb; i7; i3]. v es la tension del nodo a, i = vb/2.
  % Respuesta del libro: v = -0.2 V, i = 1.4 A.
  A = [ 1/4, -1/4,       0,         1,  0;    % nodo s
       -1/4,  1/4 + 1/3, 0,         0, -1;    % nodo a
        0,    0,         1/2 + 1/6, 0,  1;    % nodo b
        1,    0,         0,         0,  0;    % fuente de 7 V
        0,   -1,         1,         0,  0];   % fuente de 3 V: vb - va = 3
  b = [0; 0; 0; 7; 3];
  x = A \ b;
  vs = x(1); va = x(2); vb = x(3); i7 = x(4); i3 = x(5);
  P = [(vs - va)^2/4, va^2/3, vb^2/2, vb^2/6, vs*i7, (vb - va)*i3];
  r = struct('A', A, 'b', b, 'v', va, 'i', vb/2, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('v = %.4f V\ni = %.4f A\n', r.v, r.i);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = practica_3_3();
%! assert(r.v, -0.2, 1e-12);
%! assert(r.i, 1.4, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
